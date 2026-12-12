# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
class Type_t2p_rt_electron_preload_ts_JsPreloadOwne_3141a47bc1(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636353663363536333734373236663665356637303732363536633666363136343566373437335f73346137333530373236353663366636313634346637373665363537323566333633303337"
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

_linked_fn_t2p_rt_electron_preload_ts_jsWithPreload_de7f246d73 = False
def fn_t2p_rt_electron_preload_ts_jsWithPreload_de7f246d73(state, local_t2p_l10109_375710bc96_0, local_t2p_l10110_6b277c28a0_1):
    "Generated function: fn_t2p_rt_electron_preload_ts_jsWithPreload_de7f246d73"
    global _linked_fn_t2p_rt_electron_preload_ts_jsWithPreload_de7f246d73, unit_73e301235121, unit_be1e21d1ef0d
    if not _linked_fn_t2p_rt_electron_preload_ts_jsWithPreload_de7f246d73:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_be1e21d1ef0d
        _linked_fn_t2p_rt_electron_preload_ts_jsWithPreload_de7f246d73 = True
    with state._heap.frame(state, (local_t2p_l10109_375710bc96_0, local_t2p_l10110_6b277c28a0_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l10109_375710bc96_0.get()
                _roots.operands[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _roots.operands[-1].append(value_4)
                value_5 = (value_4._fields[5].get() if value_4._addressed & (1 << 5) else value_4._fields[5])
                value_6 = _roots.keep(not (value_5))
                if value_6:
                    with _roots.heap.statement_context:
                        value_7 = _Cell("t2p: preload world is retired")
                        _roots.operands[-1].append(value_7)
                        value_8 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_7)
                        _roots.operands[-1].append(value_8)
                        raise _Return(value_8)
                else:
                    pass
            with _roots.heap.statement_context:
                value_9 = state.global_t2p_rt_electron_preload_ts_owners_727____7c33dc05e5.get()
                _roots.operands[-1].append(value_9)
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9.get()
                _roots.operands[-1].append(value_10)
                value_11 = local_t2p_l10109_375710bc96_0.get()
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
                            value_16 = local_t2p_l10109_375710bc96_0.get()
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
                            value_21 = local_t2p_l10109_375710bc96_0.get()
                            _roots.operands[-1].append(value_21)
                            value_22 = _Cell(value_21)
                            _roots.operands[-1].append(value_22)
                            value_23 = local_t2p_l10110_6b277c28a0_1.get()
                            _roots.operands[-1].append(value_23)
                            value_24 = _Cell(value_23)
                            _roots.operands[-1].append(value_24)
                            def value_25(capture0, capture1):
                                def invoke():
                                    return fn_t2p_rt_electron_preload_ts_t2p_static_fn_7145ae6dee(state, capture0, capture1)
                                def clone():
                                    value_26 = capture0.get()
                                    value_27 = _Cell(value_26)
                                    value_28 = capture1.get()
                                    value_29 = value_28.clone() if value_28 is not None else None
                                    value_30 = _Cell(value_29)
                                    return value_25(value_27, value_30)
                                return _Function(fn_t2p_rt_electron_preload_ts_t2p_static_fn_7145ae6dee, invoke, clone, state._function_code(fn_t2p_rt_electron_preload_ts_t2p_static_fn_7145ae6dee), (state, capture0, capture1,))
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
                                value_34 = state.global_t2p_rt_electron_preload_ts_owners_727____7c33dc05e5.get()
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
                                        value_39 = state.global_t2p_rt_electron_preload_ts_owners_727____7c33dc05e5.get()
                                        _roots.operands[-1].append(value_39)
                                        value_40 = state.global_t2p_rt_electron_preload_ts_owners_727____7c33dc05e5.get()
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

_linked_fn_t2p_rt_electron_preload_ts_jsPreloadBind_3294c0ac6e = False
def fn_t2p_rt_electron_preload_ts_jsPreloadBind_3294c0ac6e(state, local_t2p_l10111_6f68eb72d2_0):
    "Generated function: fn_t2p_rt_electron_preload_ts_jsPreloadBind_3294c0ac6e"
    global _linked_fn_t2p_rt_electron_preload_ts_jsPreloadBind_3294c0ac6e, unit_73e301235121
    if not _linked_fn_t2p_rt_electron_preload_ts_jsPreloadBind_3294c0ac6e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_electron_preload_ts_jsPreloadBind_3294c0ac6e = True
    with state._heap.frame(state, (local_t2p_l10111_6f68eb72d2_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = state.global_t2p_rt_electron_preload_ts_owners_727____7c33dc05e5.get()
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
                        value_8 = _Cell("t2p: Electron native import requires its active isolated preload owner")
                        _roots.operands[-1].append(value_8)
                        value_9 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_8)
                        _roots.operands[-1].append(value_9)
                        _roots.operands[0].append(value_9)
                        return value_9
                else:
                    pass
            try:
                value_10 = state.global_t2p_rt_electron_preload_ts_owners_727____7c33dc05e5.get()
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10.get()
                value_12 = state.global_t2p_rt_electron_preload_ts_owners_727____7c33dc05e5.get()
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
                local_t2p_l10112_a1da53a506_20 = _roots.bind(_Cell(value_20))
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_22 = local_t2p_l10111_6f68eb72d2_0.get()
                value_23 = value_22 == "contextBridge"
                if value_23:
                    try:
                        value_24 = local_t2p_l10112_a1da53a506_20.get()
                        if value_24 is None:
                            raise PortableFault(1, None)
                        value_25 = value_24.get()
                        value_26 = (value_25._fields[2].get() if value_25._addressed & (1 << 2) else value_25._fields[2])
                        value_27 = _storage._copy_37f69ecb266d05(value_26, False)
                        _roots.operands[0].append(value_27)
                        return value_27
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_28 = local_t2p_l10111_6f68eb72d2_0.get()
                value_29 = value_28 == "ipcRenderer"
                if value_29:
                    try:
                        value_30 = local_t2p_l10112_a1da53a506_20.get()
                        if value_30 is None:
                            raise PortableFault(1, None)
                        value_31 = value_30.get()
                        value_32 = (value_31._fields[3].get() if value_31._addressed & (1 << 3) else value_31._fields[3])
                        if value_32 is None:
                            raise PortableFault(1, None)
                        value_33 = value_32.get()
                        value_34 = (value_33._fields[0].get() if value_33._addressed & (1 << 0) else value_33._fields[0])
                        value_35 = _storage._copy_37f69ecb266d05(value_34, False)
                        _roots.operands[0].append(value_35)
                        return value_35
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_36 = local_t2p_l10111_6f68eb72d2_0.get()
                value_37 = value_36 == "process"
                if value_37:
                    try:
                        value_38 = local_t2p_l10112_a1da53a506_20.get()
                        if value_38 is None:
                            raise PortableFault(1, None)
                        value_39 = value_38.get()
                        value_40 = (value_39._fields[1].get() if value_39._addressed & (1 << 1) else value_39._fields[1])
                        value_41 = _storage._copy_37f69ecb266d05(value_40, False)
                        _roots.operands[0].append(value_41)
                        return value_41
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_42 = local_t2p_l10111_6f68eb72d2_0.get()
                value_43 = "t2p: Electron preload native binding is not admitted: " + value_42
                value_44 = _Cell(value_43)
                _roots.operands[-1].append(value_44)
                value_45 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_44)
                _roots.operands[-1].append(value_45)
                _roots.operands[0].append(value_45)
                return value_45
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_preload_ts_jsPreloadOwne_c78a0e1c99 = False
def fn_t2p_rt_electron_preload_ts_jsPreloadOwne_c78a0e1c99(state, local_t2p_l10113_a1c454582a_0, local_t2p_l10114_4335aeebc0_1, local_t2p_l10115_9403558870_2, local_t2p_l10116_2333df5c15_3):
    "Generated function: fn_t2p_rt_electron_preload_ts_jsPreloadOwne_c78a0e1c99"
    global _linked_fn_t2p_rt_electron_preload_ts_jsPreloadOwne_c78a0e1c99, unit_232313f05355, unit_51fda80c043a, unit_536a46dafb24, unit_59bd8e19b0fc, unit_7687066f878b, unit_a3f5c78ce292, unit_c2ac3f5fb2c9, unit_c5fed1039dd5, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_electron_preload_ts_jsPreloadOwne_c78a0e1c99:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_electron.runtime.units.runtime_source import electron_ipc_a463f69fea as unit_536a46dafb24
        from pcc_electron.runtime.units.runtime_source import context_bridge_321602385b as unit_59bd8e19b0fc
        from pcc_js.runtime.units.runtime_source import standard_globals_36d2477e07 as unit_7687066f878b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_electron_preload_ts_jsPreloadOwne_c78a0e1c99 = True
    with state._heap.frame(state, (local_t2p_l10113_a1c454582a_0, local_t2p_l10114_4335aeebc0_1, local_t2p_l10115_9403558870_2, local_t2p_l10116_2333df5c15_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_5 = [_Cell(item) for item in ("Object", "Reflect", "String", "Boolean", "Number", "Array", "JSON", "Promise", "Error", "TypeError", "RangeError", "ReferenceError", "SyntaxError", "Symbol", "Map", "Set", "WeakMap", "WeakSet", "parseInt", "parseFloat", "isNaN", "isFinite", "undefined", "NaN", "Infinity",)]
                        value_6 = _Vector(value_5, 25)
                        local_t2p_l10117_1d74fc4490_6 = _roots.bind(_Cell(value_6))
                    finally:
                        _roots.heap.poll()
                    value_8 = _roots.keep(local_t2p_l10117_1d74fc4490_6)
                    value_9 = _roots.keep(value_8)
                local_t2p_l10118_ec759eb0ac_9 = _roots.bind(_Cell(value_9))
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_11 = _Vector([], 0)
                        local_t2p_l10119_eb852ef865_11 = _roots.bind(_Cell(value_11))
                    finally:
                        _roots.heap.poll()
                    value_13 = _roots.keep(local_t2p_l10119_eb852ef865_11)
                    value_14 = _roots.keep(value_13)
                local_t2p_l10120_4ae6e877e4_14 = _roots.bind(_Cell(value_14))
            with _roots.heap.statement_context:
                try:
                    local_t2p_l10121_5a0c806da9_15 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_17 = local_t2p_l10121_5a0c806da9_15
                            value_18 = local_t2p_l10118_ec759eb0ac_9.get()
                            if value_18 is None:
                                raise PortableFault(1, None)
                            value_19 = value_18.get()
                            value_20 = len(value_19.cells)
                            value_21 = int(value_20) & ((1 << 64) - 1)
                            value_22 = float(value_21)
                            value_23 = value_17 < value_22
                            value_24 = value_23
                        finally:
                            _roots.heap.poll()
                        if not value_24:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_25 = local_t2p_l10120_4ae6e877e4_14.get()
                                _roots.operands[-1].append(value_25)
                                if value_25 is None:
                                    raise PortableFault(1, None)
                                value_26 = value_25.get()
                                _roots.operands[-1].append(value_26)
                                value_27 = local_t2p_l10118_ec759eb0ac_9.get()
                                _roots.operands[-1].append(value_27)
                                if value_27 is None:
                                    raise PortableFault(1, None)
                                value_28 = value_27.get()
                                _roots.operands[-1].append(value_28)
                                value_29 = local_t2p_l10121_5a0c806da9_15
                                value_30 = _roots.keep(value_29)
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
                                value_33 = _roots.keep(value_26.capacity)
                                try:
                                    value_26.cells.append(_Cell(value_32))
                                    value_34 = _roots.keep(len(value_26.cells))
                                    value_26.capacity = value_33 if value_34 <= value_33 else max(value_34, max(1, value_33 * 2))
                                    if value_26.capacity != value_33:
                                        value_26.owner = object()
                                except (MemoryError, OverflowError):
                                    raise PortableFault(1, None)
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_35 = local_t2p_l10121_5a0c806da9_15
                                value_36 = value_35 + 1.0
                                local_t2p_l10121_5a0c806da9_15 = value_36
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                value_37 = local_t2p_l10120_4ae6e877e4_14.get()
                _roots.operands[-1].append(value_37)
                if value_37 is None:
                    raise PortableFault(1, None)
                value_38 = value_37.get()
                _roots.operands[-1].append(value_38)
                value_39 = _roots.keep(value_38.capacity)
                try:
                    value_38.cells.append(_Cell("process"))
                    value_40 = _roots.keep(len(value_38.cells))
                    value_38.capacity = value_39 if value_40 <= value_39 else max(value_40, max(1, value_39 * 2))
                    if value_38.capacity != value_39:
                        value_38.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            with _roots.heap.statement_context:
                value_41 = local_t2p_l10120_4ae6e877e4_14.get()
                _roots.operands[-1].append(value_41)
                if value_41 is None:
                    raise PortableFault(1, None)
                value_42 = value_41.get()
                _roots.operands[-1].append(value_42)
                value_43 = _roots.keep(value_42.capacity)
                try:
                    value_42.cells.append(_Cell("globalThis"))
                    value_44 = _roots.keep(len(value_42.cells))
                    value_42.capacity = value_43 if value_44 <= value_43 else max(value_44, max(1, value_43 * 2))
                    if value_42.capacity != value_43:
                        value_42.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            with _roots.heap.statement_context:
                value_45 = state.global_t2p_rt_core_ts_objectPrototype_13686____53729197ab.get()
                _roots.operands[-1].append(value_45)
                value_46 = _Cell(value_45)
                _roots.operands[-1].append(value_46)
                value_47 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectValue_13503____57743f0b74(state, value_46)
                _roots.operands[-1].append(value_47)
                value_48 = _Cell(value_47)
                _roots.operands[-1].append(value_48)
                value_49 = _Cell("Electron isolated preload global")
                _roots.operands[-1].append(value_49)
                value_50 = local_t2p_l10120_4ae6e877e4_14.get()
                _roots.operands[-1].append(value_50)
                value_51 = _Cell(value_50)
                _roots.operands[-1].append(value_51)
                value_52 = _Cell(False)
                _roots.operands[-1].append(value_52)
                value_53 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsHostObject_17886____2b803c377c(state, value_48, value_49, value_51, value_52)
                _roots.operands[-1].append(value_53)
                local_t2p_l10122_50b9fbc216_53 = _roots.bind(_Cell(value_53))
            with _roots.heap.statement_context:
                value_55 = state.global_t2p_rt_core_ts_objectPrototype_13686____53729197ab.get()
                _roots.operands[-1].append(value_55)
                value_56 = _Cell(value_55)
                _roots.operands[-1].append(value_56)
                value_57 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectValue_13503____57743f0b74(state, value_56)
                _roots.operands[-1].append(value_57)
                value_58 = _Cell(value_57)
                _roots.operands[-1].append(value_58)
                value_59 = _Cell("Electron sandbox process")
                _roots.operands[-1].append(value_59)
                with _roots.heap.scope_context:
                    try:
                        value_60 = _Cell("argv")
                        value_61 = _Cell("contextIsolated")
                        value_62 = _Cell("sandboxed")
                        value_63 = _Vector([value_60, value_61, value_62], 3)
                        local_t2p_l10123_4b7640a0c3_63 = _roots.bind(_Cell(value_63))
                    finally:
                        _roots.heap.poll()
                    value_65 = _roots.keep(local_t2p_l10123_4b7640a0c3_63)
                    value_66 = _roots.keep(value_65)
                value_67 = _Cell(value_66)
                _roots.operands[-1].append(value_67)
                value_68 = _Cell(False)
                _roots.operands[-1].append(value_68)
                value_69 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsHostObject_17886____2b803c377c(state, value_58, value_59, value_67, value_68)
                _roots.operands[-1].append(value_69)
                local_t2p_l10124_29b487df43_69 = _roots.bind(_Cell(value_69))
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_71 = _Vector([], 0)
                        local_t2p_l10125_07da31d8e1_71 = _roots.bind(_Cell(value_71))
                    finally:
                        _roots.heap.poll()
                    value_73 = _roots.keep(local_t2p_l10125_07da31d8e1_71)
                    value_74 = _roots.keep(value_73)
                local_t2p_l10126_a4aed2b950_74 = _roots.bind(_Cell(value_74))
            with _roots.heap.statement_context:
                try:
                    local_t2p_l10127_3d1c196346_75 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_77 = local_t2p_l10127_3d1c196346_75
                            value_78 = local_t2p_l10114_4335aeebc0_1.get()
                            if value_78 is None:
                                raise PortableFault(1, None)
                            value_79 = value_78.get()
                            value_80 = len(value_79.cells)
                            value_81 = int(value_80) & ((1 << 64) - 1)
                            value_82 = float(value_81)
                            value_83 = value_77 < value_82
                            value_84 = value_83
                        finally:
                            _roots.heap.poll()
                        if not value_84:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_85 = local_t2p_l10126_a4aed2b950_74.get()
                                _roots.operands[-1].append(value_85)
                                if value_85 is None:
                                    raise PortableFault(1, None)
                                value_86 = value_85.get()
                                _roots.operands[-1].append(value_86)
                                value_87 = local_t2p_l10114_4335aeebc0_1.get()
                                _roots.operands[-1].append(value_87)
                                if value_87 is None:
                                    raise PortableFault(1, None)
                                value_88 = value_87.get()
                                _roots.operands[-1].append(value_88)
                                value_89 = local_t2p_l10127_3d1c196346_75
                                value_90 = _roots.keep(value_89)
                                if math.isnan(value_90):
                                    value_90 = 0
                                elif math.isinf(value_90):
                                    value_90 = ((1 << 64) - 1) if value_90 > 0 else 0
                                else:
                                    value_90 = int(value_90)
                                value_91 = int(value_90) & ((1 << 64) - 1)
                                if value_91 < 0 or value_91 >= len(value_88.cells):
                                    raise PortableFault(1, None)
                                value_92 = value_88.cells[value_91].get()
                                value_93 = _Cell(value_92)
                                _roots.operands[-1].append(value_93)
                                value_94 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_93)
                                _roots.operands[-1].append(value_94)
                                value_95 = _roots.keep(value_86.capacity)
                                try:
                                    value_86.cells.append(_Cell(value_94))
                                    value_96 = _roots.keep(len(value_86.cells))
                                    value_86.capacity = value_95 if value_96 <= value_95 else max(value_96, max(1, value_95 * 2))
                                    if value_86.capacity != value_95:
                                        value_86.owner = object()
                                except (MemoryError, OverflowError):
                                    raise PortableFault(1, None)
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_97 = local_t2p_l10127_3d1c196346_75
                                value_98 = value_97 + 1.0
                                local_t2p_l10127_3d1c196346_75 = value_98
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                value_99 = local_t2p_l10124_29b487df43_69.get()
                _roots.operands[-1].append(value_99)
                value_100 = _storage._copy_37f69ecb266d05(value_99, False)
                _roots.operands[-1].append(value_100)
                value_101 = _Cell(value_100)
                _roots.operands[-1].append(value_101)
                value_102 = _Cell("argv")
                _roots.operands[-1].append(value_102)
                value_103 = local_t2p_l10126_a4aed2b950_74.get()
                _roots.operands[-1].append(value_103)
                value_104 = _Cell(value_103)
                _roots.operands[-1].append(value_104)
                value_105 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArrayNew_53399____e241504756(state, value_104)
                _roots.operands[-1].append(value_105)
                value_106 = _Cell(value_105)
                _roots.operands[-1].append(value_106)
                value_107 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_101, value_102, value_106)
            with _roots.heap.statement_context:
                value_108 = local_t2p_l10124_29b487df43_69.get()
                _roots.operands[-1].append(value_108)
                value_109 = _storage._copy_37f69ecb266d05(value_108, False)
                _roots.operands[-1].append(value_109)
                value_110 = _Cell(value_109)
                _roots.operands[-1].append(value_110)
                value_111 = _Cell("contextIsolated")
                _roots.operands[-1].append(value_111)
                value_112 = _Cell(True)
                _roots.operands[-1].append(value_112)
                value_113 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_112)
                _roots.operands[-1].append(value_113)
                value_114 = _Cell(value_113)
                _roots.operands[-1].append(value_114)
                value_115 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_110, value_111, value_114)
            with _roots.heap.statement_context:
                value_116 = local_t2p_l10124_29b487df43_69.get()
                _roots.operands[-1].append(value_116)
                value_117 = _storage._copy_37f69ecb266d05(value_116, False)
                _roots.operands[-1].append(value_117)
                value_118 = _Cell(value_117)
                _roots.operands[-1].append(value_118)
                value_119 = _Cell("sandboxed")
                _roots.operands[-1].append(value_119)
                value_120 = _Cell(True)
                _roots.operands[-1].append(value_120)
                value_121 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_120)
                _roots.operands[-1].append(value_121)
                value_122 = _Cell(value_121)
                _roots.operands[-1].append(value_122)
                value_123 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_118, value_119, value_122)
            with _roots.heap.statement_context:
                value_124 = local_t2p_l10122_50b9fbc216_53.get()
                _roots.operands[-1].append(value_124)
                value_125 = _storage._copy_37f69ecb266d05(value_124, False)
                _roots.operands[-1].append(value_125)
                value_126 = _Cell(value_125)
                _roots.operands[-1].append(value_126)
                value_127 = _Cell("process")
                _roots.operands[-1].append(value_127)
                value_128 = local_t2p_l10124_29b487df43_69.get()
                _roots.operands[-1].append(value_128)
                value_129 = _storage._copy_37f69ecb266d05(value_128, False)
                _roots.operands[-1].append(value_129)
                value_130 = _Cell(value_129)
                _roots.operands[-1].append(value_130)
                value_131 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_126, value_127, value_130)
            with _roots.heap.statement_context:
                value_132 = local_t2p_l10122_50b9fbc216_53.get()
                _roots.operands[-1].append(value_132)
                value_133 = _storage._copy_37f69ecb266d05(value_132, False)
                _roots.operands[-1].append(value_133)
                value_134 = _Cell(value_133)
                _roots.operands[-1].append(value_134)
                value_135 = _Cell("globalThis")
                _roots.operands[-1].append(value_135)
                value_136 = local_t2p_l10122_50b9fbc216_53.get()
                _roots.operands[-1].append(value_136)
                value_137 = _storage._copy_37f69ecb266d05(value_136, False)
                _roots.operands[-1].append(value_137)
                value_138 = _Cell(value_137)
                _roots.operands[-1].append(value_138)
                value_139 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_134, value_135, value_138)
            with _roots.heap.statement_context:
                try:
                    local_t2p_l10128_a3b35ae457_139 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_141 = local_t2p_l10128_a3b35ae457_139
                            value_142 = local_t2p_l10118_ec759eb0ac_9.get()
                            if value_142 is None:
                                raise PortableFault(1, None)
                            value_143 = value_142.get()
                            value_144 = len(value_143.cells)
                            value_145 = int(value_144) & ((1 << 64) - 1)
                            value_146 = float(value_145)
                            value_147 = value_141 < value_146
                            value_148 = value_147
                        finally:
                            _roots.heap.poll()
                        if not value_148:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_149 = local_t2p_l10122_50b9fbc216_53.get()
                                _roots.operands[-1].append(value_149)
                                value_150 = _storage._copy_37f69ecb266d05(value_149, False)
                                _roots.operands[-1].append(value_150)
                                value_151 = _Cell(value_150)
                                _roots.operands[-1].append(value_151)
                                value_152 = local_t2p_l10118_ec759eb0ac_9.get()
                                _roots.operands[-1].append(value_152)
                                if value_152 is None:
                                    raise PortableFault(1, None)
                                value_153 = value_152.get()
                                _roots.operands[-1].append(value_153)
                                value_154 = local_t2p_l10128_a3b35ae457_139
                                value_155 = _roots.keep(value_154)
                                if math.isnan(value_155):
                                    value_155 = 0
                                elif math.isinf(value_155):
                                    value_155 = ((1 << 64) - 1) if value_155 > 0 else 0
                                else:
                                    value_155 = int(value_155)
                                value_156 = int(value_155) & ((1 << 64) - 1)
                                if value_156 < 0 or value_156 >= len(value_153.cells):
                                    raise PortableFault(1, None)
                                value_157 = value_153.cells[value_156].get()
                                value_158 = _Cell(value_157)
                                _roots.operands[-1].append(value_158)
                                value_159 = local_t2p_l10118_ec759eb0ac_9.get()
                                _roots.operands[-1].append(value_159)
                                if value_159 is None:
                                    raise PortableFault(1, None)
                                value_160 = value_159.get()
                                _roots.operands[-1].append(value_160)
                                value_161 = local_t2p_l10128_a3b35ae457_139
                                value_162 = _roots.keep(value_161)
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
                                _roots.operands[-1].append(value_165)
                                value_166 = unit_7687066f878b.fn_t2p_rt_standard_globals_ts_jsStandardGlo_68e730b0f9(state, value_165)
                                _roots.operands[-1].append(value_166)
                                value_167 = _Cell(value_166)
                                _roots.operands[-1].append(value_167)
                                value_168 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_151, value_158, value_167)
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_169 = local_t2p_l10128_a3b35ae457_139
                                value_170 = value_169 + 1.0
                                local_t2p_l10128_a3b35ae457_139 = value_170
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                value_171 = local_t2p_l10122_50b9fbc216_53.get()
                _roots.operands[-1].append(value_171)
                value_172 = _storage._copy_37f69ecb266d05(value_171, False)
                _roots.operands[-1].append(value_172)
                value_173 = _Cell(value_172)
                _roots.operands[-1].append(value_173)
                value_174 = _Cell("NaN")
                _roots.operands[-1].append(value_174)
                if 0.0 == 0.0:
                    value_175 = float('nan') if 0.0 == 0.0 or math.isnan(0.0) else math.copysign(float('inf'), 0.0 * math.copysign(1.0, 0.0))
                else:
                    value_175 = 0.0 / 0.0
                value_176 = _Cell(value_175)
                _roots.operands[-1].append(value_176)
                value_177 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_176)
                _roots.operands[-1].append(value_177)
                value_178 = _Cell(value_177)
                _roots.operands[-1].append(value_178)
                value_179 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_173, value_174, value_178)
            with _roots.heap.statement_context:
                value_180 = local_t2p_l10122_50b9fbc216_53.get()
                _roots.operands[-1].append(value_180)
                value_181 = _storage._copy_37f69ecb266d05(value_180, False)
                _roots.operands[-1].append(value_181)
                value_182 = _Cell(value_181)
                _roots.operands[-1].append(value_182)
                value_183 = _Cell("Infinity")
                _roots.operands[-1].append(value_183)
                if 0.0 == 0.0:
                    value_184 = float('nan') if 1.0 == 0.0 or math.isnan(1.0) else math.copysign(float('inf'), 1.0 * math.copysign(1.0, 0.0))
                else:
                    value_184 = 1.0 / 0.0
                value_185 = _Cell(value_184)
                _roots.operands[-1].append(value_185)
                value_186 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_185)
                _roots.operands[-1].append(value_186)
                value_187 = _Cell(value_186)
                _roots.operands[-1].append(value_187)
                value_188 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_182, value_183, value_187)
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        def value_189():
                            def invoke(argument0):
                                return fn_t2p_rt_electron_preload_ts_t2p_static_fn_12ed3beb19(state, _Cell(argument0))
                            def clone():
                                return value_189()
                            return _Function(fn_t2p_rt_electron_preload_ts_t2p_static_fn_12ed3beb19, invoke, clone, state._function_code(fn_t2p_rt_electron_preload_ts_t2p_static_fn_12ed3beb19), (state, ))
                        value_190 = _roots.keep(value_189())
                        value_191 = _roots.keep(unit_59bd8e19b0fc.Type_t2p_rt_context_bridge_ts_JsBridgeWorld_5_f3a6f2f899(value_190))
                        local_t2p_l10129_d826c3ff6f_191 = _roots.bind(_Cell(value_191))
                    value_193 = _roots.keep(local_t2p_l10129_d826c3ff6f_191)
                    value_194 = _roots.keep(value_193)
                local_t2p_l10130_7c060fd5e7_194 = _roots.bind(_Cell(value_194))
            with _roots.heap.statement_context:
                value_196 = state.global_t2p_rt_core_ts_objectPrototype_13686____53729197ab.get()
                _roots.operands[-1].append(value_196)
                value_197 = _Cell(value_196)
                _roots.operands[-1].append(value_197)
                value_198 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectValue_13503____57743f0b74(state, value_197)
                _roots.operands[-1].append(value_198)
                value_199 = _Cell(value_198)
                _roots.operands[-1].append(value_199)
                value_200 = _Cell("Electron contextBridge")
                _roots.operands[-1].append(value_200)
                with _roots.heap.scope_context:
                    try:
                        value_201 = _Cell("exposeInMainWorld")
                        value_202 = _Cell("exposeInIsolatedWorld")
                        value_203 = _Cell("executeInMainWorld")
                        value_204 = _Vector([value_201, value_202, value_203], 3)
                        local_t2p_l10131_b614aa8c22_204 = _roots.bind(_Cell(value_204))
                    finally:
                        _roots.heap.poll()
                    value_206 = _roots.keep(local_t2p_l10131_b614aa8c22_204)
                    value_207 = _roots.keep(value_206)
                value_208 = _Cell(value_207)
                _roots.operands[-1].append(value_208)
                value_209 = _Cell(True)
                _roots.operands[-1].append(value_209)
                value_210 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsHostObject_17886____2b803c377c(state, value_199, value_200, value_208, value_209)
                _roots.operands[-1].append(value_210)
                local_t2p_l10132_9c3f7db16d_210 = _roots.bind(_Cell(value_210))
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_212 = local_t2p_l10122_50b9fbc216_53.get()
                        _roots.operands[-1].append(value_212)
                        value_213 = _storage._copy_37f69ecb266d05(value_212, False)
                        _roots.operands[-1].append(value_213)
                        value_214 = local_t2p_l10124_29b487df43_69.get()
                        _roots.operands[-1].append(value_214)
                        value_215 = _storage._copy_37f69ecb266d05(value_214, False)
                        _roots.operands[-1].append(value_215)
                        value_216 = local_t2p_l10132_9c3f7db16d_210.get()
                        _roots.operands[-1].append(value_216)
                        value_217 = _storage._copy_37f69ecb266d05(value_216, False)
                        _roots.operands[-1].append(value_217)
                        value_218 = local_t2p_l10130_7c060fd5e7_194.get()
                        _roots.operands[-1].append(value_218)
                        value_219 = _Cell(value_218)
                        _roots.operands[-1].append(value_219)
                        value_220 = local_t2p_l10116_2333df5c15_3.get()
                        _roots.operands[-1].append(value_220)
                        value_221 = _Cell(value_220)
                        _roots.operands[-1].append(value_221)
                        value_222 = unit_536a46dafb24.fn_t2p_rt_electron_ipc_ts_jsIpcRenderer_122_d98bf9e33c(state, value_219, value_221)
                        _roots.operands[-1].append(value_222)
                        value_223 = local_t2p_l10130_7c060fd5e7_194.get()
                        _roots.operands[-1].append(value_223)
                        value_224 = _roots.keep(Type_t2p_rt_electron_preload_ts_JsPreloadOwne_3141a47bc1(value_213, value_215, value_217, value_222, value_223, True))
                        local_t2p_l10133_f092da1a37_224 = _roots.bind(_Cell(value_224))
                    value_226 = _roots.keep(local_t2p_l10133_f092da1a37_224)
                    value_227 = _roots.keep(value_226)
                local_t2p_l10134_b86faf25d7_227 = _roots.bind(_Cell(value_227))
            with _roots.heap.statement_context:
                value_229 = _roots.keep(None)
                try:
                    value_231 = local_t2p_l10130_7c060fd5e7_194.get()
                    _roots.operands[-1].append(value_231)
                    if value_231 is None:
                        raise PortableFault(1, None)
                    value_232 = value_231.get()
                    _roots.operands[-1].append(value_232)
                    value_230 = value_232
                except PortableFault as value_233:
                    value_229 = value_233
                    value_230 = None
                value_234 = local_t2p_l10134_b86faf25d7_227.get()
                _roots.operands[-1].append(value_234)
                value_235 = _Cell(value_234)
                _roots.operands[-1].append(value_235)
                def value_236(capture0):
                    def invoke(argument1):
                        return fn_t2p_rt_electron_preload_ts_t2p_static_fn_7f5dc42f2c(state, capture0, _Cell(argument1))
                    def clone():
                        value_237 = capture0.get()
                        value_238 = _Cell(value_237)
                        return value_236(value_238)
                    return _Function(fn_t2p_rt_electron_preload_ts_t2p_static_fn_7f5dc42f2c, invoke, clone, state._function_code(fn_t2p_rt_electron_preload_ts_t2p_static_fn_7f5dc42f2c), (state, capture0,))
                value_239 = _roots.keep(value_236(value_235))
                if value_229 is not None:
                    raise value_229
                value_230._cell(0).value = value_239
            with _roots.heap.statement_context:
                value_240 = local_t2p_l10132_9c3f7db16d_210.get()
                _roots.operands[-1].append(value_240)
                value_241 = _storage._copy_37f69ecb266d05(value_240, False)
                _roots.operands[-1].append(value_241)
                value_242 = _Cell(value_241)
                _roots.operands[-1].append(value_242)
                value_243 = _Cell("exposeInMainWorld")
                _roots.operands[-1].append(value_243)
                value_244 = _Cell("exposeInMainWorld")
                _roots.operands[-1].append(value_244)
                value_245 = _Cell(2.0)
                _roots.operands[-1].append(value_245)
                value_246 = local_t2p_l10113_a1c454582a_0.get()
                _roots.operands[-1].append(value_246)
                value_247 = _storage._copy_37f69ecb266d05(value_246, False)
                _roots.operands[-1].append(value_247)
                value_248 = _Cell(value_247)
                _roots.operands[-1].append(value_248)
                value_249 = local_t2p_l10115_9403558870_2.get()
                _roots.operands[-1].append(value_249)
                value_250 = _Cell(value_249)
                _roots.operands[-1].append(value_250)
                value_251 = local_t2p_l10130_7c060fd5e7_194.get()
                _roots.operands[-1].append(value_251)
                value_252 = _Cell(value_251)
                _roots.operands[-1].append(value_252)
                def value_253(capture0, capture1, capture2):
                    def invoke(argument3, argument4):
                        return fn_t2p_rt_electron_preload_ts_t2p_static_fn_ee1956eac7(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_254 = capture0.get()
                        value_255 = _storage._copy_37f69ecb266d05(value_254, True)
                        value_256 = _Cell(value_255)
                        value_257 = capture1.get()
                        value_258 = _Cell(value_257)
                        value_259 = capture2.get()
                        value_260 = _Cell(value_259)
                        return value_253(value_256, value_258, value_260)
                    return _Function(fn_t2p_rt_electron_preload_ts_t2p_static_fn_ee1956eac7, invoke, clone, state._function_code(fn_t2p_rt_electron_preload_ts_t2p_static_fn_ee1956eac7), (state, capture0, capture1, capture2,))
                value_261 = _roots.keep(value_253(value_248, value_250, value_252))
                value_262 = _Cell(value_261)
                _roots.operands[-1].append(value_262)
                value_263 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsFunctionWithArity_68263_5f7e8be83f(state, value_244, value_245, value_262)
                _roots.operands[-1].append(value_263)
                value_264 = _Cell(value_263)
                _roots.operands[-1].append(value_264)
                value_265 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_242, value_243, value_264)
            try:
                value_266 = local_t2p_l10134_b86faf25d7_227.get()
                _roots.operands[0].append(value_266)
                return value_266
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_preload_ts_jsPreloadStar_3a25e9c5df(state, local_t2p_l10135_188c2666a4_0, local_t2p_l10136_b8ba632e20_1) -> None:
    "Generated function: fn_t2p_rt_electron_preload_ts_jsPreloadStar_3a25e9c5df"
    with state._heap.frame(state, (local_t2p_l10135_188c2666a4_0, local_t2p_l10136_b8ba632e20_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l10135_188c2666a4_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l10136_b8ba632e20_1.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                def value_7(capture0):
                    def invoke():
                        return fn_t2p_rt_electron_preload_ts_t2p_static_fn_db4e147ba9(state, capture0)
                    def clone():
                        value_8 = capture0.get()
                        value_9 = _Cell(value_8)
                        return value_7(value_9)
                    return _Function(fn_t2p_rt_electron_preload_ts_t2p_static_fn_db4e147ba9, invoke, clone, state._function_code(fn_t2p_rt_electron_preload_ts_t2p_static_fn_db4e147ba9), (state, capture0,))
                value_10 = _roots.keep(value_7(value_6))
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = fn_t2p_rt_electron_preload_ts_jsWithPreload_de7f246d73(state, value_4, value_11)
                _roots.operands[-1].append(value_12)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_preload_ts_jsPreloadReti_8fd5acc08a = False
def fn_t2p_rt_electron_preload_ts_jsPreloadReti_8fd5acc08a(state, local_t2p_l10137_83c1291315_0) -> None:
    "Generated function: fn_t2p_rt_electron_preload_ts_jsPreloadReti_8fd5acc08a"
    global _linked_fn_t2p_rt_electron_preload_ts_jsPreloadReti_8fd5acc08a, unit_536a46dafb24
    if not _linked_fn_t2p_rt_electron_preload_ts_jsPreloadReti_8fd5acc08a:
        from pcc_electron.runtime.units.runtime_source import electron_ipc_a463f69fea as unit_536a46dafb24
        _linked_fn_t2p_rt_electron_preload_ts_jsPreloadReti_8fd5acc08a = True
    with state._heap.frame(state, (local_t2p_l10137_83c1291315_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l10137_83c1291315_0.get()
                _roots.operands[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _roots.operands[-1].append(value_3)
                value_4 = (value_3._fields[3].get() if value_3._addressed & (1 << 3) else value_3._fields[3])
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = unit_536a46dafb24.fn_t2p_rt_electron_ipc_ts_jsIpcRetire_5144__7f69aaa785(state, value_5)
            try:
                value_7 = None
                try:
                    value_9 = local_t2p_l10137_83c1291315_0.get()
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
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_preload_ts_t2p_static_fn_93b810a770(state, local_t2p_l10138_d21c304aeb_0, local_t2p_l10139_a66f89d434_1):
    "Generated function: fn_t2p_rt_electron_preload_ts_t2p_static_fn_93b810a770"
    with state._heap.frame(state, (local_t2p_l10138_d21c304aeb_0, local_t2p_l10139_a66f89d434_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l10138_d21c304aeb_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l10139_a66f89d434_1.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = fn_t2p_rt_electron_preload_ts_jsWithPreload_de7f246d73(state, value_4, value_6)
                _roots.operands[-1].append(value_7)
                _roots.operands[0].append(value_7)
                return value_7
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_preload_ts_t2p_static_fn_7145ae6dee = False
def fn_t2p_rt_electron_preload_ts_t2p_static_fn_7145ae6dee(state, local_t2p_l10140_56c80a5e84_0, local_t2p_l10141_922a2ba5c4_1):
    "Generated function: fn_t2p_rt_electron_preload_ts_t2p_static_fn_7145ae6dee"
    global _linked_fn_t2p_rt_electron_preload_ts_t2p_static_fn_7145ae6dee, unit_73e301235121, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_electron_preload_ts_t2p_static_fn_7145ae6dee:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_electron_preload_ts_t2p_static_fn_7145ae6dee = True
    with state._heap.frame(state, (local_t2p_l10140_56c80a5e84_0, local_t2p_l10141_922a2ba5c4_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_3 = local_t2p_l10140_56c80a5e84_0.get()
                        _roots.operands[-1].append(value_3)
                        value_4 = _Cell(value_3)
                        _roots.operands[-1].append(value_4)
                        def value_5(capture0):
                            def invoke(argument1):
                                return fn_t2p_rt_electron_preload_ts_t2p_static_fn_93b810a770(state, capture0, _Cell(argument1))
                            def clone():
                                value_6 = capture0.get()
                                value_7 = _Cell(value_6)
                                return value_5(value_7)
                            return _Function(fn_t2p_rt_electron_preload_ts_t2p_static_fn_93b810a770, invoke, clone, state._function_code(fn_t2p_rt_electron_preload_ts_t2p_static_fn_93b810a770), (state, capture0,))
                        value_8 = _roots.keep(value_5(value_4))
                        value_9 = _roots.keep(unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsExecutionScope_1448____12e397c61c(value_8))
                        local_t2p_l10142_a1011ec423_9 = _roots.bind(_Cell(value_9))
                    value_11 = _roots.keep(local_t2p_l10142_a1011ec423_9)
                    value_12 = _roots.keep(value_11)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = unit_73e301235121.fn_t2p_rt_core_ts_jsSwapExecutionScope_1716_b0398c301e(state, value_13)
                _roots.operands[-1].append(value_14)
                local_t2p_l10143_97a073eb56_14 = _roots.bind(_Cell(value_14))
            with _roots.heap.statement_context:
                value_16 = _roots.keep(None)
                try:
                    try:
                        with _roots.heap.statement_context:
                            value_18 = local_t2p_l10141_922a2ba5c4_1.get()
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
                                value_20 = local_t2p_l10143_97a073eb56_14.get()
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

def fn_t2p_rt_electron_preload_ts_t2p_static_fn_12ed3beb19(state, local_t2p_l10144_59cf3d306b_0):
    "Generated function: fn_t2p_rt_electron_preload_ts_t2p_static_fn_12ed3beb19"
    with state._heap.frame(state, (local_t2p_l10144_59cf3d306b_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l10144_59cf3d306b_0.get()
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

def fn_t2p_rt_electron_preload_ts_t2p_static_fn_7f5dc42f2c(state, local_t2p_l10145_2c79213d18_0, local_t2p_l10146_08cf0b3b96_1):
    "Generated function: fn_t2p_rt_electron_preload_ts_t2p_static_fn_7f5dc42f2c"
    with state._heap.frame(state, (local_t2p_l10145_2c79213d18_0, local_t2p_l10146_08cf0b3b96_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l10145_2c79213d18_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l10146_08cf0b3b96_1.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = fn_t2p_rt_electron_preload_ts_jsWithPreload_de7f246d73(state, value_4, value_6)
                _roots.operands[-1].append(value_7)
                _roots.operands[0].append(value_7)
                return value_7
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_preload_ts_t2p_static_fn_ee1956eac7 = False
def fn_t2p_rt_electron_preload_ts_t2p_static_fn_ee1956eac7(state, local_t2p_l10147_11dddcedfc_0, local_t2p_l10148_38efe2bd6b_1, local_t2p_l10149_dced62cbf1_2, local_t2p_l10150_8ca4514bd6_3, local_t2p_l10151_1dade8e324_4):
    "Generated function: fn_t2p_rt_electron_preload_ts_t2p_static_fn_ee1956eac7"
    global _linked_fn_t2p_rt_electron_preload_ts_t2p_static_fn_ee1956eac7, unit_59bd8e19b0fc, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_preload_ts_t2p_static_fn_ee1956eac7:
        from pcc_electron.runtime.units.runtime_source import context_bridge_321602385b as unit_59bd8e19b0fc
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_preload_ts_t2p_static_fn_ee1956eac7 = True
    with state._heap.frame(state, (local_t2p_l10147_11dddcedfc_0, local_t2p_l10148_38efe2bd6b_1, local_t2p_l10149_dced62cbf1_2, local_t2p_l10150_8ca4514bd6_3, local_t2p_l10151_1dade8e324_4,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_6 = local_t2p_l10151_1dade8e324_4.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(0.0)
                _roots.operands[-1].append(value_8)
                value_9 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_7, value_8)
                _roots.operands[-1].append(value_9)
                local_t2p_l10152_7957288295_9 = _roots.bind(_Cell(value_9))
            with _roots.heap.statement_context:
                value_11 = local_t2p_l10152_7957288295_9.get()
                _roots.operands[-1].append(value_11)
                value_12 = _storage._read_tag_37f69ecb266d05(value_11, _roots.operands[-1])
                value_13 = value_12 != 4
                if value_13:
                    with _roots.heap.statement_context:
                        value_14 = _Cell("t2p: contextBridge API key conversion needs native evidence")
                        _roots.operands[-1].append(value_14)
                        value_15 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_14)
                        _roots.operands[-1].append(value_15)
                        _roots.operands[0].append(value_15)
                        return value_15
                else:
                    pass
            with _roots.heap.statement_context:
                value_16 = local_t2p_l10147_11dddcedfc_0.get()
                _roots.operands[-1].append(value_16)
                value_17 = _storage._copy_37f69ecb266d05(value_16, False)
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = local_t2p_l10152_7957288295_9.get()
                _roots.operands[-1].append(value_19)
                if value_19.tag != 4:
                    raise PortableFault(1, None)
                value_20 = value_19._read(0)
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                value_22 = local_t2p_l10151_1dade8e324_4.get()
                _roots.operands[-1].append(value_22)
                value_23 = _Cell(value_22)
                _roots.operands[-1].append(value_23)
                value_24 = _Cell(1.0)
                _roots.operands[-1].append(value_24)
                value_25 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_23, value_24)
                _roots.operands[-1].append(value_25)
                value_26 = _Cell(value_25)
                _roots.operands[-1].append(value_26)
                value_27 = local_t2p_l10149_dced62cbf1_2.get()
                _roots.operands[-1].append(value_27)
                value_28 = _Cell(value_27)
                _roots.operands[-1].append(value_28)
                value_29 = local_t2p_l10148_38efe2bd6b_1.get()
                _roots.operands[-1].append(value_29)
                value_30 = _Cell(value_29)
                _roots.operands[-1].append(value_30)
                value_31 = unit_59bd8e19b0fc.fn_t2p_rt_context_bridge_ts_jsBridgeExpose__f99e6078c3(state, value_18, value_21, value_26, value_28, value_30)
            with _roots.heap.statement_context:
                value_32 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_32)
                _roots.operands[0].append(value_32)
                return value_32
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_preload_ts_t2p_static_fn_db4e147ba9 = False
def fn_t2p_rt_electron_preload_ts_t2p_static_fn_db4e147ba9(state, local_t2p_l10153_58b790da22_0):
    "Generated function: fn_t2p_rt_electron_preload_ts_t2p_static_fn_db4e147ba9"
    global _linked_fn_t2p_rt_electron_preload_ts_t2p_static_fn_db4e147ba9, unit_5f1acd6a945c, unit_8bbb157562b1, unit_fa6768f26563
    if not _linked_fn_t2p_rt_electron_preload_ts_t2p_static_fn_db4e147ba9:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_t2p_rt_electron_preload_ts_t2p_static_fn_db4e147ba9 = True
    with state._heap.frame(state, (local_t2p_l10153_58b790da22_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l10153_58b790da22_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleLink_94_0f9f9ae2ac(state, value_3)
            with _roots.heap.statement_context:
                value_5 = local_t2p_l10153_58b790da22_0.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleStart_12817____6ce2d8e4df(state, value_6)
            with _roots.heap.statement_context:
                value_8 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_8)
                _roots.operands[0].append(value_8)
                return value_8
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_preload_ts_owners_727____13dd62cc2e(state):
    "Generated function: fn_t2p_rt_electron_preload_ts_owners_727____13dd62cc2e"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l45842_3b3a64c7b6_1 = _roots.bind(_Cell(value_1))
                    finally:
                        _roots.heap.poll()
                    value_3 = _roots.keep(local_t2p_l45842_3b3a64c7b6_1)
                    value_4 = _roots.keep(value_3)
                _roots.operands[0].append(value_4)
                return value_4
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_preload_ts_t2p_u7432705f_b1a85b8df2(state):
    "Generated function: fn_t2p_rt_electron_preload_ts_t2p_u7432705f_b1a85b8df2"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_electron_preload_ts_owners_727____13dd62cc2e(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value
