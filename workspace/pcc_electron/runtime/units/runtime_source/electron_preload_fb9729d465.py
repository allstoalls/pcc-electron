# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
class Type_t2p_rt_electron_preload_ts_JsPreloadOwne_3141a47bc1(_RecordFields):
    "Source record: t2p_u7432705f72745f656c656374726f6e5f7072656c6f61645f7473_s4a735072656c6f61644f776e65725f363037"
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
def fn_t2p_rt_electron_preload_ts_jsWithPreload_de7f246d73(state, local_t2p_l1_135d58562b_0, local_t2p_l2_2f5406a576_1, _by_value=False):
    "Generated function: fn_t2p_rt_electron_preload_ts_jsWithPreload_de7f246d73"
    if not _by_value:
        local_t2p_l1_135d58562b_0 = local_t2p_l1_135d58562b_0._value if not local_t2p_l1_135d58562b_0._state else local_t2p_l1_135d58562b_0.get()
        local_t2p_l2_2f5406a576_1 = local_t2p_l2_2f5406a576_1._value if not local_t2p_l2_2f5406a576_1._state else local_t2p_l2_2f5406a576_1.get()
    global _linked_fn_t2p_rt_electron_preload_ts_jsWithPreload_de7f246d73, unit_978244ecfe9e, unit_9cf40e83cb9a
    if not _linked_fn_t2p_rt_electron_preload_ts_jsWithPreload_de7f246d73:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        _linked_fn_t2p_rt_electron_preload_ts_jsWithPreload_de7f246d73 = True
    try:
        value_3 = local_t2p_l1_135d58562b_0
        if value_3 is None:
            raise PortableFault(1, None)
        value_4 = value_3._value if not value_3._state else value_3.get()
        value_5 = (value_4._fields[5].get() if value_4._addressed & (1 << 5) else value_4._fields[5])
        value_6 = not (value_5)
        if value_6:
            value_7 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: preload world is retired", True)
            raise _Return(value_7)
        else:
            pass
        value_8 = state.global_t2p_rt_electron_preload_ts_owners_727____7c33dc05e5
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
                        return fn_t2p_rt_electron_preload_ts_t2p_static_fn_7145ae6dee(state, capture0, capture1)
                    def clone():
                        value_23 = capture0._value if not capture0._state else capture0.get()
                        value_24 = _Cell(value_23)
                        value_25 = capture1._value if not capture1._state else capture1.get()
                        value_26 = value_25.clone() if value_25 is not None else None
                        value_27 = _Cell(value_26)
                        return value_22(value_24, value_27)
                    return _Function(fn_t2p_rt_electron_preload_ts_t2p_static_fn_7145ae6dee, invoke, clone, state._function_code(fn_t2p_rt_electron_preload_ts_t2p_static_fn_7145ae6dee), (state, capture0, capture1,))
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
                    value_30 = state.global_t2p_rt_electron_preload_ts_owners_727____7c33dc05e5
                    value_30 = value_30._value if not value_30._state else value_30.get()
                    if value_30 is None:
                        raise PortableFault(1, None)
                    value_31 = value_30._value if not value_30._state else value_30.get()
                    value_32 = len(value_31.cells)
                    value_33 = int(value_32) & ((1 << 64) - 1)
                    value_34 = value_33 > 0
                    if value_34:
                        value_35 = state.global_t2p_rt_electron_preload_ts_owners_727____7c33dc05e5
                        value_35 = value_35._value if not value_35._state else value_35.get()
                        value_36 = state.global_t2p_rt_electron_preload_ts_owners_727____7c33dc05e5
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

_linked_fn_t2p_rt_electron_preload_ts_jsPreloadBind_3294c0ac6e = False
def fn_t2p_rt_electron_preload_ts_jsPreloadBind_3294c0ac6e(state, local_t2p_l3_4724bf89c3_0, _by_value=False):
    "Generated function: fn_t2p_rt_electron_preload_ts_jsPreloadBind_3294c0ac6e"
    if not _by_value:
        local_t2p_l3_4724bf89c3_0 = local_t2p_l3_4724bf89c3_0._value if not local_t2p_l3_4724bf89c3_0._state else local_t2p_l3_4724bf89c3_0.get()
    global _linked_fn_t2p_rt_electron_preload_ts_jsPreloadBind_3294c0ac6e, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_preload_ts_jsPreloadBind_3294c0ac6e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_preload_ts_jsPreloadBind_3294c0ac6e = True
    try:
        value_2 = state.global_t2p_rt_electron_preload_ts_owners_727____7c33dc05e5
        value_2 = value_2._value if not value_2._state else value_2.get()
        if value_2 is None:
            raise PortableFault(1, None)
        value_3 = value_2._value if not value_2._state else value_2.get()
        value_4 = len(value_3.cells)
        value_5 = int(value_4) & ((1 << 64) - 1)
        value_6 = float(value_5)
        value_7 = value_6 == 0.0
        if value_7:
            value_8 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: Electron native import requires its active isolated preload owner", True)
            return value_8
        else:
            pass
        value_9 = state.global_t2p_rt_electron_preload_ts_owners_727____7c33dc05e5
        value_9 = value_9._value if not value_9._state else value_9.get()
        if value_9 is None:
            raise PortableFault(1, None)
        value_10 = value_9._value if not value_9._state else value_9.get()
        value_11 = state.global_t2p_rt_electron_preload_ts_owners_727____7c33dc05e5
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
        value_22 = value_21 == "contextBridge"
        if value_22:
            value_23 = local_t2p_l4_683efe3e44_19
            if value_23 is None:
                raise PortableFault(1, None)
            value_24 = value_23._value if not value_23._state else value_23.get()
            value_25 = (value_24._fields[2].get() if value_24._addressed & (1 << 2) else value_24._fields[2])
            return value_25
        else:
            pass
        value_26 = local_t2p_l3_4724bf89c3_0
        value_27 = value_26 == "ipcRenderer"
        if value_27:
            value_28 = local_t2p_l4_683efe3e44_19
            if value_28 is None:
                raise PortableFault(1, None)
            value_29 = value_28._value if not value_28._state else value_28.get()
            value_30 = (value_29._fields[3].get() if value_29._addressed & (1 << 3) else value_29._fields[3])
            if value_30 is None:
                raise PortableFault(1, None)
            value_31 = value_30._value if not value_30._state else value_30.get()
            value_32 = (value_31._fields[0].get() if value_31._addressed & (1 << 0) else value_31._fields[0])
            return value_32
        else:
            pass
        value_33 = local_t2p_l3_4724bf89c3_0
        value_34 = value_33 == "process"
        if value_34:
            value_35 = local_t2p_l4_683efe3e44_19
            if value_35 is None:
                raise PortableFault(1, None)
            value_36 = value_35._value if not value_35._state else value_35.get()
            value_37 = (value_36._fields[1].get() if value_36._addressed & (1 << 1) else value_36._fields[1])
            return value_37
        else:
            pass
        value_38 = local_t2p_l3_4724bf89c3_0
        value_39 = "t2p: Electron preload native binding is not admitted: " + value_38
        value_40 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_39, True)
        return value_40
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_preload_ts_jsPreloadOwne_c78a0e1c99 = False
def fn_t2p_rt_electron_preload_ts_jsPreloadOwne_c78a0e1c99(state, local_t2p_l5_b0cb50bf84_0, local_t2p_l6_67104717c4_1, local_t2p_l7_cf2c831fd4_2, local_t2p_l8_73d7c64049_3, _by_value=False):
    "Generated function: fn_t2p_rt_electron_preload_ts_jsPreloadOwne_c78a0e1c99"
    if not _by_value:
        local_t2p_l5_b0cb50bf84_0 = local_t2p_l5_b0cb50bf84_0._value if not local_t2p_l5_b0cb50bf84_0._state else local_t2p_l5_b0cb50bf84_0.get()
        local_t2p_l6_67104717c4_1 = local_t2p_l6_67104717c4_1._value if not local_t2p_l6_67104717c4_1._state else local_t2p_l6_67104717c4_1.get()
        local_t2p_l7_cf2c831fd4_2 = local_t2p_l7_cf2c831fd4_2._value if not local_t2p_l7_cf2c831fd4_2._state else local_t2p_l7_cf2c831fd4_2.get()
        local_t2p_l8_73d7c64049_3 = local_t2p_l8_73d7c64049_3._value if not local_t2p_l8_73d7c64049_3._state else local_t2p_l8_73d7c64049_3.get()
    global _linked_fn_t2p_rt_electron_preload_ts_jsPreloadOwne_c78a0e1c99, unit_232313f05355, unit_51fda80c043a, unit_536a46dafb24, unit_59bd8e19b0fc, unit_7687066f878b, unit_7b3fe7ddb961, unit_c2ac3f5fb2c9, unit_c5fed1039dd5, unit_de618a50001c, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_electron_preload_ts_jsPreloadOwne_c78a0e1c99:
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
        _linked_fn_t2p_rt_electron_preload_ts_jsPreloadOwne_c78a0e1c99 = True
    try:
        value_5 = [_Cell(item) for item in ("Object", "Reflect", "String", "Boolean", "Number", "Array", "JSON", "Promise", "Error", "TypeError", "RangeError", "ReferenceError", "SyntaxError", "Symbol", "Map", "Set", "WeakMap", "WeakSet", "parseInt", "parseFloat", "isNaN", "isFinite", "undefined", "NaN", "Infinity",)]
        value_6 = _Vector(value_5, 25)
        local_t2p_l9_48b1474cb7_6 = _Cell(value_6)
        value_8 = local_t2p_l9_48b1474cb7_6
        value_9 = value_8
        local_t2p_l10_bfb1783f2d_9 = value_9
        value_11 = _Vector([], 0)
        local_t2p_l11_3de17e38ad_11 = _Cell(value_11)
        value_13 = local_t2p_l11_3de17e38ad_11
        value_14 = value_13
        local_t2p_l12_ce5cecb714_14 = value_14
        local_t2p_l13_7c5e0b83ce_15 = 0.0
        while True:
            value_17 = local_t2p_l13_7c5e0b83ce_15
            value_18 = local_t2p_l10_bfb1783f2d_9
            if value_18 is None:
                raise PortableFault(1, None)
            value_19 = value_18._value if not value_18._state else value_18.get()
            value_20 = len(value_19.cells)
            value_21 = int(value_20) & ((1 << 64) - 1)
            value_22 = float(value_21)
            value_23 = value_17 < value_22
            value_24 = value_23
            if not value_24:
                break
            try:
                value_25 = local_t2p_l12_ce5cecb714_14
                if value_25 is None:
                    raise PortableFault(1, None)
                value_26 = value_25._value if not value_25._state else value_25.get()
                value_27 = local_t2p_l10_bfb1783f2d_9
                if value_27 is None:
                    raise PortableFault(1, None)
                value_28 = value_27._value if not value_27._state else value_27.get()
                value_29 = local_t2p_l13_7c5e0b83ce_15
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
                value_32 = value_28.cells[value_31]
                value_32 = value_32._value if not value_32._state else value_32.get()
                value_33 = value_26.capacity
                try:
                    value_26.cells.append(_Cell(value_32))
                    value_34 = len(value_26.cells)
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
                value_35 = local_t2p_l13_7c5e0b83ce_15
                value_36 = value_35 + 1.0
                local_t2p_l13_7c5e0b83ce_15 = value_36
            except _Continue:
                continue
            except _Break:
                break
        value_37 = local_t2p_l12_ce5cecb714_14
        if value_37 is None:
            raise PortableFault(1, None)
        value_38 = value_37._value if not value_37._state else value_37.get()
        value_39 = value_38.capacity
        try:
            value_38.cells.append(_Cell("process"))
            value_40 = len(value_38.cells)
            value_38.capacity = value_39 if value_40 <= value_39 else max(value_40, max(1, value_39 * 2))
            if value_38.capacity != value_39:
                value_38.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        value_41 = local_t2p_l12_ce5cecb714_14
        if value_41 is None:
            raise PortableFault(1, None)
        value_42 = value_41._value if not value_41._state else value_41.get()
        value_43 = value_42.capacity
        try:
            value_42.cells.append(_Cell("globalThis"))
            value_44 = len(value_42.cells)
            value_42.capacity = value_43 if value_44 <= value_43 else max(value_44, max(1, value_43 * 2))
            if value_42.capacity != value_43:
                value_42.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        value_45 = state.global_t2p_rt_core_ts_objectPrototype_16414____7e3378045c
        value_45 = value_45._value if not value_45._state else value_45.get()
        value_46 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_45, True)
        value_47 = local_t2p_l12_ce5cecb714_14
        value_48 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsHostObject_21786____a2bb7f5640(state, value_46, "Electron isolated preload global", value_47, False, True)
        local_t2p_l14_1e0578a88a_48 = value_48
        value_50 = state.global_t2p_rt_core_ts_objectPrototype_16414____7e3378045c
        value_50 = value_50._value if not value_50._state else value_50.get()
        value_51 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_50, True)
        value_52 = _Cell("argv")
        value_53 = _Cell("contextIsolated")
        value_54 = _Cell("sandboxed")
        value_55 = _Vector([value_52, value_53, value_54], 3)
        local_t2p_l15_c11a0aeb31_55 = _Cell(value_55)
        value_57 = local_t2p_l15_c11a0aeb31_55
        value_58 = value_57
        value_59 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsHostObject_21786____a2bb7f5640(state, value_51, "Electron sandbox process", value_58, False, True)
        local_t2p_l16_0ee134e0ea_59 = value_59
        value_61 = _Vector([], 0)
        local_t2p_l17_abcbcd630c_61 = _Cell(value_61)
        value_63 = local_t2p_l17_abcbcd630c_61
        value_64 = value_63
        local_t2p_l18_8601e4b9fd_64 = value_64
        local_t2p_l19_4c1a73dcb3_65 = 0.0
        while True:
            value_67 = local_t2p_l19_4c1a73dcb3_65
            value_68 = local_t2p_l6_67104717c4_1
            if value_68 is None:
                raise PortableFault(1, None)
            value_69 = value_68._value if not value_68._state else value_68.get()
            value_70 = len(value_69.cells)
            value_71 = int(value_70) & ((1 << 64) - 1)
            value_72 = float(value_71)
            value_73 = value_67 < value_72
            value_74 = value_73
            if not value_74:
                break
            try:
                value_75 = local_t2p_l18_8601e4b9fd_64
                if value_75 is None:
                    raise PortableFault(1, None)
                value_76 = value_75._value if not value_75._state else value_75.get()
                value_77 = local_t2p_l6_67104717c4_1
                if value_77 is None:
                    raise PortableFault(1, None)
                value_78 = value_77._value if not value_77._state else value_77.get()
                value_79 = local_t2p_l19_4c1a73dcb3_65
                value_80 = value_79
                if math.isnan(value_80):
                    value_80 = 0
                elif math.isinf(value_80):
                    value_80 = ((1 << 64) - 1) if value_80 > 0 else 0
                else:
                    value_80 = int(value_80)
                value_81 = int(value_80) & ((1 << 64) - 1)
                if value_81 < 0 or value_81 >= len(value_78.cells):
                    raise PortableFault(1, None)
                value_82 = value_78.cells[value_81]
                value_82 = value_82._value if not value_82._state else value_82.get()
                value_83 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_82, True)
                value_84 = value_76.capacity
                try:
                    value_76.cells.append(_Cell(value_83))
                    value_85 = len(value_76.cells)
                    value_76.capacity = value_84 if value_85 <= value_84 else max(value_85, max(1, value_84 * 2))
                    if value_76.capacity != value_84:
                        value_76.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_86 = local_t2p_l19_4c1a73dcb3_65
                value_87 = value_86 + 1.0
                local_t2p_l19_4c1a73dcb3_65 = value_87
            except _Continue:
                continue
            except _Break:
                break
        value_88 = local_t2p_l16_0ee134e0ea_59
        value_89 = local_t2p_l18_8601e4b9fd_64
        value_90 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_89, True)
        value_91 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_88, "argv", value_90, True)
        value_92 = local_t2p_l16_0ee134e0ea_59
        value_93 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, True, True)
        value_94 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_92, "contextIsolated", value_93, True)
        value_95 = local_t2p_l16_0ee134e0ea_59
        value_96 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, True, True)
        value_97 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_95, "sandboxed", value_96, True)
        value_98 = local_t2p_l14_1e0578a88a_48
        value_99 = local_t2p_l16_0ee134e0ea_59
        value_100 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_98, "process", value_99, True)
        value_101 = local_t2p_l14_1e0578a88a_48
        value_102 = local_t2p_l14_1e0578a88a_48
        value_103 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_101, "globalThis", value_102, True)
        local_t2p_l20_414de710bd_103 = 0.0
        while True:
            value_105 = local_t2p_l20_414de710bd_103
            value_106 = local_t2p_l10_bfb1783f2d_9
            if value_106 is None:
                raise PortableFault(1, None)
            value_107 = value_106._value if not value_106._state else value_106.get()
            value_108 = len(value_107.cells)
            value_109 = int(value_108) & ((1 << 64) - 1)
            value_110 = float(value_109)
            value_111 = value_105 < value_110
            value_112 = value_111
            if not value_112:
                break
            try:
                value_113 = local_t2p_l14_1e0578a88a_48
                value_114 = local_t2p_l10_bfb1783f2d_9
                if value_114 is None:
                    raise PortableFault(1, None)
                value_115 = value_114._value if not value_114._state else value_114.get()
                value_116 = local_t2p_l20_414de710bd_103
                value_117 = value_116
                if math.isnan(value_117):
                    value_117 = 0
                elif math.isinf(value_117):
                    value_117 = ((1 << 64) - 1) if value_117 > 0 else 0
                else:
                    value_117 = int(value_117)
                value_118 = int(value_117) & ((1 << 64) - 1)
                if value_118 < 0 or value_118 >= len(value_115.cells):
                    raise PortableFault(1, None)
                value_119 = value_115.cells[value_118]
                value_119 = value_119._value if not value_119._state else value_119.get()
                value_120 = local_t2p_l10_bfb1783f2d_9
                if value_120 is None:
                    raise PortableFault(1, None)
                value_121 = value_120._value if not value_120._state else value_120.get()
                value_122 = local_t2p_l20_414de710bd_103
                value_123 = value_122
                if math.isnan(value_123):
                    value_123 = 0
                elif math.isinf(value_123):
                    value_123 = ((1 << 64) - 1) if value_123 > 0 else 0
                else:
                    value_123 = int(value_123)
                value_124 = int(value_123) & ((1 << 64) - 1)
                if value_124 < 0 or value_124 >= len(value_121.cells):
                    raise PortableFault(1, None)
                value_125 = value_121.cells[value_124]
                value_125 = value_125._value if not value_125._state else value_125.get()
                value_126 = unit_7687066f878b.fn_t2p_rt_standard_globals_ts_jsStandardGlo_efb1370898(state, value_125, True)
                value_127 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_113, value_119, value_126, True)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_128 = local_t2p_l20_414de710bd_103
                value_129 = value_128 + 1.0
                local_t2p_l20_414de710bd_103 = value_129
            except _Continue:
                continue
            except _Break:
                break
        value_130 = local_t2p_l14_1e0578a88a_48
        if 0.0 == 0.0:
            value_131 = float('nan') if 0.0 == 0.0 or math.isnan(0.0) else math.copysign(float('inf'), 0.0 * math.copysign(1.0, 0.0))
        else:
            value_131 = 0.0 / 0.0
        value_132 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_131, True)
        value_133 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_130, "NaN", value_132, True)
        value_134 = local_t2p_l14_1e0578a88a_48
        if 0.0 == 0.0:
            value_135 = float('nan') if 1.0 == 0.0 or math.isnan(1.0) else math.copysign(float('inf'), 1.0 * math.copysign(1.0, 0.0))
        else:
            value_135 = 1.0 / 0.0
        value_136 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_135, True)
        value_137 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_134, "Infinity", value_136, True)
        def value_138():
            def invoke(argument0):
                return fn_t2p_rt_electron_preload_ts_t2p_static_fn_12ed3beb19(state, _Cell(argument0))
            def clone():
                return value_138()
            return _Function(fn_t2p_rt_electron_preload_ts_t2p_static_fn_12ed3beb19, invoke, clone, state._function_code(fn_t2p_rt_electron_preload_ts_t2p_static_fn_12ed3beb19), (state, ))
        value_139 = value_138()
        value_140 = unit_59bd8e19b0fc.Type_t2p_rt_context_bridge_ts_JsBridgeWorld_5_f3a6f2f899(value_139)
        local_t2p_l21_5df930dc86_140 = _Cell(value_140)
        value_142 = local_t2p_l21_5df930dc86_140
        value_143 = value_142
        local_t2p_l22_ac72df1520_143 = value_143
        value_145 = state.global_t2p_rt_core_ts_objectPrototype_16414____7e3378045c
        value_145 = value_145._value if not value_145._state else value_145.get()
        value_146 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_145, True)
        value_147 = _Cell("exposeInMainWorld")
        value_148 = _Cell("exposeInIsolatedWorld")
        value_149 = _Cell("executeInMainWorld")
        value_150 = _Vector([value_147, value_148, value_149], 3)
        local_t2p_l23_70c7383ef8_150 = _Cell(value_150)
        value_152 = local_t2p_l23_70c7383ef8_150
        value_153 = value_152
        value_154 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsHostObject_21786____a2bb7f5640(state, value_146, "Electron contextBridge", value_153, True, True)
        local_t2p_l24_80c640f929_154 = value_154
        value_156 = local_t2p_l14_1e0578a88a_48
        value_157 = local_t2p_l16_0ee134e0ea_59
        value_158 = local_t2p_l24_80c640f929_154
        value_159 = local_t2p_l22_ac72df1520_143
        value_160 = local_t2p_l8_73d7c64049_3
        value_161 = unit_536a46dafb24.fn_t2p_rt_electron_ipc_ts_jsIpcRenderer_122_d98bf9e33c(state, value_159, value_160, True)
        value_162 = local_t2p_l22_ac72df1520_143
        value_163 = Type_t2p_rt_electron_preload_ts_JsPreloadOwne_3141a47bc1(value_156, value_157, value_158, value_161, value_162, True)
        local_t2p_l25_e68f9c066f_163 = _Cell(value_163)
        value_165 = local_t2p_l25_e68f9c066f_163
        value_166 = value_165
        local_t2p_l26_3953cfda15_166 = value_166
        value_168 = None
        try:
            value_170 = local_t2p_l22_ac72df1520_143
            if value_170 is None:
                raise PortableFault(1, None)
            value_171 = value_170._value if not value_170._state else value_170.get()
            value_169 = value_171
        except PortableFault as value_172:
            value_168 = value_172
            value_169 = None
        value_173 = local_t2p_l26_3953cfda15_166
        value_174 = _Cell(value_173)
        def value_175(capture0):
            def invoke(argument1):
                return fn_t2p_rt_electron_preload_ts_t2p_static_fn_7f5dc42f2c(state, capture0, _Cell(argument1))
            def clone():
                value_176 = capture0._value if not capture0._state else capture0.get()
                value_177 = _Cell(value_176)
                return value_175(value_177)
            return _Function(fn_t2p_rt_electron_preload_ts_t2p_static_fn_7f5dc42f2c, invoke, clone, state._function_code(fn_t2p_rt_electron_preload_ts_t2p_static_fn_7f5dc42f2c), (state, capture0,))
        value_178 = value_175(value_174)
        if value_168 is not None:
            raise value_168
        value_169._cell(0).value = value_178
        value_179 = local_t2p_l24_80c640f929_154
        value_180 = local_t2p_l5_b0cb50bf84_0
        value_181 = _Cell(value_180)
        value_182 = local_t2p_l7_cf2c831fd4_2
        value_183 = _Cell(value_182)
        value_184 = local_t2p_l22_ac72df1520_143
        value_185 = _Cell(value_184)
        def value_186(capture0, capture1, capture2):
            def invoke(argument3, argument4):
                return fn_t2p_rt_electron_preload_ts_t2p_static_fn_ee1956eac7(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
            def clone():
                value_187 = capture0._value if not capture0._state else capture0.get()
                value_188 = _storage._copy_e18b50ad06c684(value_187, True)
                value_189 = _Cell(value_188)
                value_190 = capture1._value if not capture1._state else capture1.get()
                value_191 = _Cell(value_190)
                value_192 = capture2._value if not capture2._state else capture2.get()
                value_193 = _Cell(value_192)
                return value_186(value_189, value_191, value_193)
            return _Function(fn_t2p_rt_electron_preload_ts_t2p_static_fn_ee1956eac7, invoke, clone, state._function_code(fn_t2p_rt_electron_preload_ts_t2p_static_fn_ee1956eac7), (state, capture0, capture1, capture2,))
        value_194 = value_186(value_181, value_183, value_185)
        value_195 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "exposeInMainWorld", 2.0, value_194, True)
        value_196 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_179, "exposeInMainWorld", value_195, True)
        value_197 = local_t2p_l26_3953cfda15_166
        return value_197
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_preload_ts_jsPreloadStar_3a25e9c5df(state, local_t2p_l27_bbe1d21ecf_0, local_t2p_l28_fa5f01525c_1, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_electron_preload_ts_jsPreloadStar_3a25e9c5df"
    if not _by_value:
        local_t2p_l27_bbe1d21ecf_0 = local_t2p_l27_bbe1d21ecf_0._value if not local_t2p_l27_bbe1d21ecf_0._state else local_t2p_l27_bbe1d21ecf_0.get()
        local_t2p_l28_fa5f01525c_1 = local_t2p_l28_fa5f01525c_1._value if not local_t2p_l28_fa5f01525c_1._state else local_t2p_l28_fa5f01525c_1.get()
    try:
        value_3 = local_t2p_l27_bbe1d21ecf_0
        value_4 = local_t2p_l28_fa5f01525c_1
        value_5 = _Cell(value_4)
        def value_6(capture0):
            def invoke():
                return fn_t2p_rt_electron_preload_ts_t2p_static_fn_db4e147ba9(state, capture0)
            def clone():
                value_7 = capture0._value if not capture0._state else capture0.get()
                value_8 = _Cell(value_7)
                return value_6(value_8)
            return _Function(fn_t2p_rt_electron_preload_ts_t2p_static_fn_db4e147ba9, invoke, clone, state._function_code(fn_t2p_rt_electron_preload_ts_t2p_static_fn_db4e147ba9), (state, capture0,))
        value_9 = value_6(value_5)
        value_10 = fn_t2p_rt_electron_preload_ts_jsWithPreload_de7f246d73(state, value_3, value_9, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_preload_ts_jsPreloadReti_8fd5acc08a = False
def fn_t2p_rt_electron_preload_ts_jsPreloadReti_8fd5acc08a(state, local_t2p_l29_4c5d1997b2_0, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_electron_preload_ts_jsPreloadReti_8fd5acc08a"
    if not _by_value:
        local_t2p_l29_4c5d1997b2_0 = local_t2p_l29_4c5d1997b2_0._value if not local_t2p_l29_4c5d1997b2_0._state else local_t2p_l29_4c5d1997b2_0.get()
    global _linked_fn_t2p_rt_electron_preload_ts_jsPreloadReti_8fd5acc08a, unit_536a46dafb24
    if not _linked_fn_t2p_rt_electron_preload_ts_jsPreloadReti_8fd5acc08a:
        from pcc_electron.runtime.units.runtime_source import electron_ipc_a463f69fea as unit_536a46dafb24
        _linked_fn_t2p_rt_electron_preload_ts_jsPreloadReti_8fd5acc08a = True
    try:
        value_2 = local_t2p_l29_4c5d1997b2_0
        if value_2 is None:
            raise PortableFault(1, None)
        value_3 = value_2._value if not value_2._state else value_2.get()
        value_4 = (value_3._fields[3].get() if value_3._addressed & (1 << 3) else value_3._fields[3])
        value_5 = unit_536a46dafb24.fn_t2p_rt_electron_ipc_ts_jsIpcRetire_5144__7f69aaa785(state, value_4, True)
        value_6 = None
        try:
            value_8 = local_t2p_l29_4c5d1997b2_0
            if value_8 is None:
                raise PortableFault(1, None)
            value_9 = value_8._value if not value_8._state else value_8.get()
            value_7 = value_9
        except PortableFault as value_10:
            value_6 = value_10
            value_7 = None
        if value_6 is not None:
            raise value_6
        value_7._cell(5).value = False
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_preload_ts_t2p_static_fn_93b810a770(state, local_t2p_l30_f4b3324412_0, local_t2p_l31_c45a39a612_1, _by_value=False):
    "Generated function: fn_t2p_rt_electron_preload_ts_t2p_static_fn_93b810a770"
    if not _by_value:
        local_t2p_l30_f4b3324412_0 = local_t2p_l30_f4b3324412_0._value if not local_t2p_l30_f4b3324412_0._state else local_t2p_l30_f4b3324412_0.get()
        local_t2p_l31_c45a39a612_1 = local_t2p_l31_c45a39a612_1._value if not local_t2p_l31_c45a39a612_1._state else local_t2p_l31_c45a39a612_1.get()
    try:
        value_3 = local_t2p_l30_f4b3324412_0
        value_4 = local_t2p_l31_c45a39a612_1
        value_5 = fn_t2p_rt_electron_preload_ts_jsWithPreload_de7f246d73(state, value_3, value_4, True)
        return value_5
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_preload_ts_t2p_static_fn_7145ae6dee = False
def fn_t2p_rt_electron_preload_ts_t2p_static_fn_7145ae6dee(state, local_t2p_l32_adacdc6612_0, local_t2p_l33_2273933e52_1, _by_value=False):
    "Generated function: fn_t2p_rt_electron_preload_ts_t2p_static_fn_7145ae6dee"
    if not _by_value:
        local_t2p_l32_adacdc6612_0 = local_t2p_l32_adacdc6612_0._value if not local_t2p_l32_adacdc6612_0._state else local_t2p_l32_adacdc6612_0.get()
        local_t2p_l33_2273933e52_1 = local_t2p_l33_2273933e52_1._value if not local_t2p_l33_2273933e52_1._state else local_t2p_l33_2273933e52_1.get()
    global _linked_fn_t2p_rt_electron_preload_ts_t2p_static_fn_7145ae6dee, unit_4d89f1d7a209, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_electron_preload_ts_t2p_static_fn_7145ae6dee:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_electron_preload_ts_t2p_static_fn_7145ae6dee = True
    try:
        value_3 = local_t2p_l32_adacdc6612_0
        value_4 = _Cell(value_3)
        def value_5(capture0):
            def invoke(argument1):
                return fn_t2p_rt_electron_preload_ts_t2p_static_fn_93b810a770(state, capture0, _Cell(argument1))
            def clone():
                value_6 = capture0._value if not capture0._state else capture0.get()
                value_7 = _Cell(value_6)
                return value_5(value_7)
            return _Function(fn_t2p_rt_electron_preload_ts_t2p_static_fn_93b810a770, invoke, clone, state._function_code(fn_t2p_rt_electron_preload_ts_t2p_static_fn_93b810a770), (state, capture0,))
        value_8 = value_5(value_4)
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsExecutionScope_2225____50b3a3d4d3(value_8)
        local_t2p_l34_ff37ecc8ca_9 = _Cell(value_9)
        value_11 = local_t2p_l34_ff37ecc8ca_9
        value_12 = value_11
        value_13 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSwapExecutionScope_2493_beb2d0ea34(state, value_12, True)
        local_t2p_l35_b2aa569bbd_13 = value_13
        value_15 = None
        try:
            try:
                value_17 = local_t2p_l33_2273933e52_1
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
                    value_19 = local_t2p_l35_b2aa569bbd_13
                    value_20 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSwapExecutionScope_2493_beb2d0ea34(state, value_19, True)
            except BaseException as value_16:
                value_15 = value_16
        if value_15 is not None:
            raise value_15
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_preload_ts_t2p_static_fn_12ed3beb19(state, local_t2p_l36_817f2a98e4_0, _by_value=False):
    "Generated function: fn_t2p_rt_electron_preload_ts_t2p_static_fn_12ed3beb19"
    if not _by_value:
        local_t2p_l36_817f2a98e4_0 = local_t2p_l36_817f2a98e4_0._value if not local_t2p_l36_817f2a98e4_0._state else local_t2p_l36_817f2a98e4_0.get()
    try:
        value_2 = local_t2p_l36_817f2a98e4_0
        if value_2 is None:
            raise PortableFault(1, None)
        value_3 = value_2.invoke()
        return value_3
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_preload_ts_t2p_static_fn_7f5dc42f2c(state, local_t2p_l37_91a9f6584d_0, local_t2p_l38_1ba6fabe56_1, _by_value=False):
    "Generated function: fn_t2p_rt_electron_preload_ts_t2p_static_fn_7f5dc42f2c"
    if not _by_value:
        local_t2p_l37_91a9f6584d_0 = local_t2p_l37_91a9f6584d_0._value if not local_t2p_l37_91a9f6584d_0._state else local_t2p_l37_91a9f6584d_0.get()
        local_t2p_l38_1ba6fabe56_1 = local_t2p_l38_1ba6fabe56_1._value if not local_t2p_l38_1ba6fabe56_1._state else local_t2p_l38_1ba6fabe56_1.get()
    try:
        value_3 = local_t2p_l37_91a9f6584d_0
        value_4 = local_t2p_l38_1ba6fabe56_1
        value_5 = fn_t2p_rt_electron_preload_ts_jsWithPreload_de7f246d73(state, value_3, value_4, True)
        return value_5
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_preload_ts_t2p_static_fn_ee1956eac7 = False
def fn_t2p_rt_electron_preload_ts_t2p_static_fn_ee1956eac7(state, local_t2p_l39_f5e4bdac94_0, local_t2p_l40_8779ef86a9_1, local_t2p_l41_2e65edf862_2, local_t2p_l42_cf6373f4d7_3, local_t2p_l43_afdf41e8b9_4, _by_value=False):
    "Generated function: fn_t2p_rt_electron_preload_ts_t2p_static_fn_ee1956eac7"
    if not _by_value:
        local_t2p_l39_f5e4bdac94_0 = local_t2p_l39_f5e4bdac94_0._value if not local_t2p_l39_f5e4bdac94_0._state else local_t2p_l39_f5e4bdac94_0.get()
        local_t2p_l40_8779ef86a9_1 = local_t2p_l40_8779ef86a9_1._value if not local_t2p_l40_8779ef86a9_1._state else local_t2p_l40_8779ef86a9_1.get()
        local_t2p_l41_2e65edf862_2 = local_t2p_l41_2e65edf862_2._value if not local_t2p_l41_2e65edf862_2._state else local_t2p_l41_2e65edf862_2.get()
        local_t2p_l43_afdf41e8b9_4 = local_t2p_l43_afdf41e8b9_4._value if not local_t2p_l43_afdf41e8b9_4._state else local_t2p_l43_afdf41e8b9_4.get()
    global _linked_fn_t2p_rt_electron_preload_ts_t2p_static_fn_ee1956eac7, unit_51fda80c043a, unit_59bd8e19b0fc, unit_978244ecfe9e, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_preload_ts_t2p_static_fn_ee1956eac7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_electron.runtime.units.runtime_source import context_bridge_321602385b as unit_59bd8e19b0fc
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_preload_ts_t2p_static_fn_ee1956eac7 = True
    try:
        value_6 = local_t2p_l43_afdf41e8b9_4
        value_7 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_6, 0.0, True)
        local_t2p_l44_98e87f3811_7 = value_7
        value_9 = local_t2p_l44_98e87f3811_7
        value_10 = value_9.tag
        value_11 = value_10 != 4
        if value_11:
            value_12 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: contextBridge API key conversion needs native evidence", True)
            return value_12
        else:
            pass
        value_13 = local_t2p_l39_f5e4bdac94_0
        value_14 = local_t2p_l44_98e87f3811_7
        if value_14.tag != 4:
            raise PortableFault(1, None)
        value_15 = (value_14._payload[0] if type(value_14._payload) is tuple else value_14._payload[0].get())
        value_16 = local_t2p_l43_afdf41e8b9_4
        value_17 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_16, 1.0, True)
        value_18 = local_t2p_l41_2e65edf862_2
        value_19 = local_t2p_l40_8779ef86a9_1
        value_20 = unit_59bd8e19b0fc.fn_t2p_rt_context_bridge_ts_jsBridgeExpose__f99e6078c3(state, value_13, value_15, value_17, value_18, value_19, True)
        value_21 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        return value_21
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_preload_ts_t2p_static_fn_db4e147ba9 = False
def fn_t2p_rt_electron_preload_ts_t2p_static_fn_db4e147ba9(state, local_t2p_l45_43479e4ff3_0, _by_value=False):
    "Generated function: fn_t2p_rt_electron_preload_ts_t2p_static_fn_db4e147ba9"
    if not _by_value:
        local_t2p_l45_43479e4ff3_0 = local_t2p_l45_43479e4ff3_0._value if not local_t2p_l45_43479e4ff3_0._state else local_t2p_l45_43479e4ff3_0.get()
    global _linked_fn_t2p_rt_electron_preload_ts_t2p_static_fn_db4e147ba9, unit_5f1acd6a945c, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_t2p_rt_electron_preload_ts_t2p_static_fn_db4e147ba9:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_t2p_rt_electron_preload_ts_t2p_static_fn_db4e147ba9 = True
    try:
        value_2 = local_t2p_l45_43479e4ff3_0
        value_3 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleLink_10_6092b55bac(state, value_2, True)
        value_4 = local_t2p_l45_43479e4ff3_0
        value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleStart_14678____e20f16cd43(state, value_4, True)
        value_6 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        return value_6
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_preload_ts_owners_727____13dd62cc2e(state):
    "Generated function: fn_t2p_rt_electron_preload_ts_owners_727____13dd62cc2e"
    try:
        value_1 = _Vector([], 0)
        local_t2p_l0_f2d30b3280_1 = _Cell(value_1)
        value_3 = local_t2p_l0_f2d30b3280_1
        value_4 = value_3
        return value_4
        return None
    except _Return as returned:
        return returned.value
